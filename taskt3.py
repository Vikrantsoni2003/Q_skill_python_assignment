import streamlit as st
import numpy as np
import pandas as pd
from PIL import Image
import io

# Page configuration
st.set_page_config(
    page_title="Matrix Operations Tool",
    page_icon="🧮",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .matrix-box {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        border: 2px solid #1f77b4;
        margin: 10px 0;
    }
    .result-box {
        background-color: #e8f4f8;
        padding: 20px;
        border-radius: 10px;
        border: 2px solid #2ecc71;
        margin: 10px 0;
    }
    .error-box {
        background-color: #ffe6e6;
        padding: 15px;
        border-radius: 10px;
        border: 2px solid #e74c3c;
    }
    .info-text {
        font-size: 0.9rem;
        color: #666;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
        font-weight: bold;
    }
    .sidebar-info {
        padding: 10px;
        background-color: #f0f2f6;
        border-radius: 5px;
        margin-top: 20px;
    }
</style>
""", unsafe_allow_html=True)

def parse_matrix_input(text_input, rows, cols):
    """Parse matrix input from text area."""
    try:
        if not text_input.strip():
            return None
            
        # Split by lines and then by spaces/commas
        lines = text_input.strip().split('\n')
        matrix = []
        
        for i, line in enumerate(lines[:rows]):
            # Replace commas with spaces and split
            values = line.replace(',', ' ').split()
            if len(values) != cols:
                raise ValueError(f"Row {i+1} has {len(values)} values, expected {cols}")
            row = [float(v) for v in values]
            matrix.append(row)
            
        if len(matrix) != rows:
            raise ValueError(f"Expected {rows} rows, got {len(matrix)}")
            
        return np.array(matrix)
    except Exception as e:
        st.error(f"Input Error: {str(e)}")
        return None

def matrix_to_latex(matrix, name=""):
    """Convert matrix to LaTeX format."""
    if matrix is None or matrix.size == 0:
        return ""
    
    rows = " \\\\ ".join([" & ".join([f"{x:.2f}" for x in row]) for row in matrix])
    latex = f"{name} = \\\\begin{{bmatrix}} {rows} \\\\end{{bmatrix}}"
    return latex

def display_matrix_card(matrix, title, color="blue"):
    """Display matrix in a styled card."""
    if matrix is None:
        return
    
    with st.container():
        st.markdown(f"### {title}")
        st.markdown(f"**Shape:** {matrix.shape}")
        
        # Create DataFrame for better display
        df = pd.DataFrame(matrix)
        st.dataframe(df, use_container_width=True, hide_index=True)
        
        # Show LaTeX representation
        with st.expander("View as LaTeX"):
            st.latex(matrix_to_latex(matrix, title.split()[0]))

def main():
    # Header
    st.markdown('<h1 class="main-header">🧮 Matrix Operations Tool</h1>', unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        operation = st.selectbox(
            "Select Operation",
            [
                "Matrix Addition (+)",
                "Matrix Subtraction (-)", 
                "Matrix Multiplication (×)",
                "Matrix Transpose (T)",
                "Matrix Determinant (det)",
                "Matrix Inverse (⁻¹)",
                "Scalar Multiplication (×)",
                "Element-wise Multiplication (⊙)",
                "Matrix Power (A^n)"
            ]
        )
        
        st.markdown("---")
        
        # Quick presets
        st.subheader("📋 Quick Presets")
        if st.button("Identity Matrix (3×3)"):
            st.session_state.preset_A = "1 0 0\n0 1 0\n0 0 1"
        if st.button("Example Matrix A (2×3)"):
            st.session_state.preset_A = "1 2 3\n4 5 6"
        if st.button("Example Matrix B (3×2)"):
            st.session_state.preset_A = "1 2\n3 4\n5 6"
            
        st.markdown("---")
        
        with st.expander("ℹ️ How to Use"):
            st.markdown("""
            1. Select an operation from the dropdown
            2. Enter matrix dimensions
            3. Input values (space or comma separated)
            4. Click **Calculate** to see results
            
            **Input Format:**
            - One row per line
            - Values separated by spaces or commas
            - Example: `1 2 3` or `1, 2, 3`
            """)
    
    # Main content area
    col1, col2 = st.columns(2)
    
    # Matrix A Input
    with col1:
        st.markdown("### 📝 Matrix A")
        
        if "preset_A" in st.session_state:
            default_A = st.session_state.preset_A
            del st.session_state.preset_A
        else:
            default_A = ""
        
        rows_A = st.number_input("Rows", min_value=1, max_value=10, value=3, key="rows_A")
        cols_A = st.number_input("Columns", min_value=1, max_value=10, value=3, key="cols_A")
        
        input_A = st.text_area(
            "Enter values (one row per line)",
            value=default_A,
            height=150,
            key="input_A",
            placeholder="1 0 0\n0 1 0\n0 0 1"
        )
        
        matrix_A = parse_matrix_input(input_A, int(rows_A), int(cols_A))
        
        if matrix_A is not None:
            display_matrix_card(matrix_A, "Preview: Matrix A", "blue")
    
    # Matrix B or Scalar Input (if needed)
    with col2:
        needs_B = operation in ["Matrix Addition (+)", "Matrix Subtraction (-)", 
                               "Matrix Multiplication (×)", "Element-wise Multiplication (⊙)"]
        needs_scalar = operation == "Scalar Multiplication (×)"
        needs_power = operation == "Matrix Power (A^n)"
        
        if needs_B:
            st.markdown("### 📝 Matrix B")
            rows_B = st.number_input("Rows", min_value=1, max_value=10, value=3, key="rows_B")
            cols_B = st.number_input("Columns", min_value=1, max_value=10, value=3, key="cols_B")
            
            input_B = st.text_area(
                "Enter values (one row per line)",
                height=150,
                key="input_B",
                placeholder="1 0 0\n0 1 0\n0 0 1"
            )
            
            matrix_B = parse_matrix_input(input_B, int(rows_B), int(cols_B))
            
            if matrix_B is not None:
                display_matrix_card(matrix_B, "Preview: Matrix B", "green")
            else:
                matrix_B = None
                
        elif needs_scalar:
            st.markdown("### 🔢 Scalar Value")
            scalar = st.number_input("Enter scalar", value=2.0, format="%.4f")
            matrix_B = None
            
        elif needs_power:
            st.markdown("### 🔢 Power")
            power = st.number_input("Enter power (integer)", value=2, min_value=0)
            matrix_B = None
            
        else:
            st.info("This operation requires only Matrix A")
            matrix_B = None
    
    # Calculate Button
    st.markdown("---")
    calc_col1, calc_col2, calc_col3 = st.columns([1, 2, 1])
    with calc_col2:
        calculate = st.button("🚀 CALCULATE", type="primary", use_container_width=True)
    
    # Results Section
    if calculate:
        st.markdown("---")
        st.markdown("## 📊 Results")
        
        if matrix_A is None:
            st.error("Please enter valid Matrix A")
            return
            
        try:
            if operation == "Matrix Addition (+)":
                if matrix_B is None:
                    st.error("Please enter Matrix B")
                    return
                if matrix_A.shape != matrix_B.shape:
                    st.error(f"Shape mismatch: A{matrix_A.shape} ≠ B{matrix_B.shape}")
                    return
                    
                result = matrix_A + matrix_B
                st.success("✅ Addition successful!")
                
                cols = st.columns(3)
                with cols[0]:
                    display_matrix_card(matrix_A, "Matrix A", "blue")
                with cols[1]:
                    display_matrix_card(matrix_B, "Matrix B", "green")
                with cols[2]:
                    display_matrix_card(result, "A + B", "red")
                
                # Show calculation
                with st.expander("See calculation details"):
                    st.latex(f"{matrix_to_latex(matrix_A, 'A')} + {matrix_to_latex(matrix_B, 'B')} = {matrix_to_latex(result, 'Result')}")
            
            elif operation == "Matrix Subtraction (-)":
                if matrix_B is None:
                    st.error("Please enter Matrix B")
                    return
                if matrix_A.shape != matrix_B.shape:
                    st.error(f"Shape mismatch: A{matrix_A.shape} ≠ B{matrix_B.shape}")
                    return
                    
                result = matrix_A - matrix_B
                st.success("✅ Subtraction successful!")
                
                cols = st.columns(3)
                with cols[0]:
                    display_matrix_card(matrix_A, "Matrix A", "blue")
                with cols[1]:
                    display_matrix_card(matrix_B, "Matrix B", "green")
                with cols[2]:
                    display_matrix_card(result, "A - B", "red")
            
            elif operation == "Matrix Multiplication (×)":
                if matrix_B is None:
                    st.error("Please enter Matrix B")
                    return
                if matrix_A.shape[1] != matrix_B.shape[0]:
                    st.error(f"Incompatible shapes for multiplication: A{matrix_A.shape} × B{matrix_B.shape}")
                    st.info("Columns of A must equal rows of B")
                    return
                    
                result = np.matmul(matrix_A, matrix_B)
                st.success("✅ Multiplication successful!")
                
                cols = st.columns(3)
                with cols[0]:
                    display_matrix_card(matrix_A, "Matrix A", "blue")
                with cols[1]:
                    display_matrix_card(matrix_B, "Matrix B", "green")
                with cols[2]:
                    display_matrix_card(result, "A × B", "red")
                
                st.info(f"Result shape: {matrix_A.shape[0]} × {matrix_B.shape[1]} = {result.shape}")
            
            elif operation == "Matrix Transpose (T)":
                result = matrix_A.T
                st.success("✅ Transpose successful!")
                
                cols = st.columns(2)
                with cols[0]:
                    display_matrix_card(matrix_A, "Original Matrix A", "blue")
                with cols[1]:
                    display_matrix_card(result, "A^T (Transpose)", "red")
                
                st.info(f"Shape changed from {matrix_A.shape} to {result.shape}")
            
            elif operation == "Matrix Determinant (det)":
                if matrix_A.shape[0] != matrix_A.shape[1]:
                    st.error("Matrix must be square (n × n) to calculate determinant")
                    return
                    
                det = np.linalg.det(matrix_A)
                
                col1, col2 = st.columns(2)
                with col1:
                    display_matrix_card(matrix_A, "Matrix A", "blue")
                with col2:
                    st.markdown("### Determinant")
                    st.markdown(f"<h2 style='color: #2ecc71;'>|A| = {det:.6f}</h2>", unsafe_allow_html=True)
                    
                    if abs(det) < 1e-10:
                        st.warning("⚠️ Matrix is singular (determinant ≈ 0)")
                    else:
                        st.success("✅ Matrix is invertible")
            
            elif operation == "Matrix Inverse (⁻¹)":
                if matrix_A.shape[0] != matrix_A.shape[1]:
                    st.error("Matrix must be square (n × n) to calculate inverse")
                    return
                
                det = np.linalg.det(matrix_A)
                if abs(det) < 1e-10:
                    st.error("Matrix is singular (determinant = 0). Inverse does not exist.")
                    return
                    
                result = np.linalg.inv(matrix_A)
                st.success("✅ Inverse calculated successfully!")
                
                cols = st.columns(2)
                with cols[0]:
                    display_matrix_card(matrix_A, "Original Matrix A", "blue")
                    with st.expander("Properties"):
                        st.write(f"Determinant: {det:.6f}")
                with cols[1]:
                    display_matrix_card(result, "A⁻¹ (Inverse)", "red")
                
                # Verification
                verification = np.matmul(matrix_A, result)
                st.markdown("### ✅ Verification (A × A⁻¹ ≈ I)")
                display_matrix_card(verification, "A × A⁻¹", "purple")
            
            elif operation == "Scalar Multiplication (×)":
                result = scalar * matrix_A
                st.success(f"✅ Multiplied by {scalar}")
                
                cols = st.columns(2)
                with cols[0]:
                    display_matrix_card(matrix_A, "Matrix A", "blue")
                    st.markdown(f"**Scalar:** {scalar}")
                with cols[1]:
                    display_matrix_card(result, f"{scalar} × A", "red")
            
            elif operation == "Element-wise Multiplication (⊙)":
                if matrix_B is None:
                    st.error("Please enter Matrix B")
                    return
                if matrix_A.shape != matrix_B.shape:
                    st.error(f"Shape mismatch for element-wise operation: A{matrix_A.shape} ≠ B{matrix_B.shape}")
                    return
                    
                result = np.multiply(matrix_A, matrix_B)
                st.success("✅ Element-wise multiplication successful!")
                
                cols = st.columns(3)
                with cols[0]:
                    display_matrix_card(matrix_A, "Matrix A", "blue")
                with cols[1]:
                    display_matrix_card(matrix_B, "Matrix B", "green")
                with cols[2]:
                    display_matrix_card(result, "A ⊙ B (Hadamard)", "red")
            
            elif operation == "Matrix Power (A^n)":
                if matrix_A.shape[0] != matrix_A.shape[1]:
                    st.error("Matrix must be square for power operation")
                    return
                    
                result = np.linalg.matrix_power(matrix_A, int(power))
                st.success(f"✅ Matrix raised to power {power}")
                
                cols = st.columns(2)
                with cols[0]:
                    display_matrix_card(matrix_A, "Matrix A", "blue")
                with cols[1]:
                    display_matrix_card(result, f"A^{power}", "red")
                
                if power == 0:
                    st.info("Any matrix to power 0 is the Identity matrix")
            
            # Download result
            if 'result' in locals():
                st.markdown("---")
                st.markdown("### 💾 Download Result")
                
                # Convert to CSV
                result_df = pd.DataFrame(result)
                csv = result_df.to_csv(index=False, header=False)
                
                col1, col2 = st.columns(2)
                with col1:
                    st.download_button(
                        label="Download as CSV",
                        data=csv,
                        file_name="matrix_result.csv",
                        mime="text/csv"
                    )
                with col2:
                    # Copy to clipboard button (simulated)
                    result_str = '\n'.join([' '.join([f"{x:.4f}" for x in row]) for row in result])
                    st.code(result_str, language="text")
                    st.caption("Copy the text above to use in other applications")
                
        except Exception as e:
            st.error(f"Calculation error: {str(e)}")
            st.exception(e)

if __name__ == "__main__":
    main()